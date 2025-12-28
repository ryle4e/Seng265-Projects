/* survey.c */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <ctype.h>

#define MAX_QUES 20
#define MAX_OPT 20
#define MAX_LINE 5000
#define MAX_STR 1000

/*storage*/
static char questions[MAX_QUES][MAX_STR];
static char options[MAX_OPT][MAX_STR];

static long count[MAX_QUES][MAX_OPT] = {{0}}; /*number of people that chose an option for a certain question*/
static double sum[MAX_QUES] = {0.0}; /*sum of answer indexes' across respondents for a question*/

/*number of questions, options parsed and number of respondents*/
static int num_ques = 0;
static int num_opt = 0;
static int respondents = 0;

/*remove trailing new lines*/
static void trim_line(char *s){
    int n = (int) strlen(s);
    while (n>0 && (s[n-1] == '\n' || s[n-1] == '\r')) { /*remove trailing white spaces after each lines*/
        s[--n] = '\0';
    }
}

/* trim spaces on both ends of a token*/
static char* trim_token(char *t) {
    if (!t) return t;
    while (*t == '\n' || *t == '\t') { /*skip the leading white space*/
        t++;
    }
    int n = (int)strlen(t);
    while (n > 0 && (t[n-1] == '\n' || t[n-1] == '\t')) { /*remove trailing white spaces*/
        t[--n] = '\0';
    }
    return t;
}


/*skip comment and empty lines*/
static int skip_lines(char *line, int capacity) {
    while (fgets(line, capacity, stdin)) {
        if (line[0] =='#') { /*ignore comments*/
            continue;
        }
        trim_line(line);
        if (line[0] == '\0') { /*ignore empty lines*/
            continue;
        }
        return 1; /*returns 1 if a line was read*/
    }
    return 0; /*return 0 on EOF*/
}

/*look up option index (1 for disagree to 4 for agree)*/
static int answer_index(char*ans){
    for (int i = 0; i < num_opt; i++) {
        if (strcmp(ans, options[i]) == 0) {
            return i;
        }
    }
    return -1; /*if not found*/
}

int main() {
    char line[MAX_LINE];
    char *tok;
    int print_freq = 0;
    int print_avg = 0;

    /*switches between printing frequencies or average*/
    if (!skip_lines(line, sizeof(line))) {
        return 0;
    }
    tok = strtok(line, ",");
    tok = trim_token(tok);
    if (tok) { /*if the first number is 1, program prints frequency*/
        if (strcmp(tok, "1") == 0) { /*tokenize and then search if token is 1*/
            print_freq = 1;
        }
    }
    tok = strtok(NULL, ",");
    tok = trim_token(tok);
    if (tok) { /*if the second number is 1, program prints average*/
        if (strcmp(tok, "1") == 0) { /*tokenize and then search if token is 1*/
            print_avg = 1;
        }
    }

    /*questions*/
    if (!skip_lines(line, (int)sizeof(line))) {
        return 0;
    }
    tok = strtok(line, ";"); /*split questions by ";"*/
    while (tok && num_ques < MAX_QUES) {
        tok = trim_token(tok); /*trim possible white spaces*/
        strncpy(questions[num_ques], tok, MAX_STR-1); /*copy question tokens to a string for modification*/
        questions[num_ques][MAX_STR-1] = '\0'; /*null termination*/
        num_ques++;
        tok = strtok(NULL, ";"); /*continue to the next question split by ";"*/
    }

    /*options*/
    if (!skip_lines(line, (int)sizeof(line))) {
        return 0;
    }
    tok = strtok(line, ","); /*tokenize options seperated by ","*/
    while (tok && num_opt < MAX_OPT) {
        tok = trim_token(tok);
        strncpy(options[num_opt], tok, MAX_STR-1);
        options[num_opt][MAX_STR-1] = '\0';
        num_opt++;
        tok = strtok(NULL, ",");
    }

    /*responses*/
    while (skip_lines(line, (int)sizeof(line))) {
        int q = 0;
        tok = strtok(line, ",");
        while (tok && q < num_ques) {
            tok = trim_token(tok);
            int ans_index = answer_index(tok);
            count[q][ans_index]++; 
            sum[q] += (ans_index + 1);
            q++;
            tok = strtok(NULL, ",");
        }
        if (q == num_ques) {
            respondents++;
        }
    }

    /*output*/
    printf("ECS Student Survey\n");
    printf("SURVEY RESPONSE STATISTICS\n\n");
    printf("NUMBER OF RESPONDENTS: %d\n\n", respondents);
    printf("#####\n");

    if (print_freq) {
        printf("FOR EACH QUESTION/ASSERTION BELOW, RELATIVE PERCENTUAL FREQUENCIES ARE COMPUTED FOR EACH LEVEL OF AGREEMENT\n\n");
        /*access each question*/
        for (int q = 0; q < num_ques; q++) {
            printf("%d. %s\n", q + 1, questions[q]);
            /*for each question, get the amount of respondents of each options and calculate the frequency*/
            for (int a = 0; a < num_opt; a++) {
                double freq;
                if (respondents > 0) {
                    freq = 100.0 * count[q][a] / respondents;
                } else {
                    freq = 0.0; /*no respondents, frequency is 0*/
                }
                printf("%.2f: %s\n", freq, options[a]);
            }
            if(q < num_ques - 1) {
                printf("\n");
            }
        }
    }

    if (print_freq && print_avg) {
    printf("\n#####\n");
}

    if (print_avg) {
        printf("FOR EACH QUESTION/ASSERTION BELOW, THE AVERAGE RESPONSE IS SHOWN (FROM 1-DISAGREEMENT TO 4-AGREEMENT)\n\n");
        /*access each question*/
        for (int q = 0; q < num_ques; q++) {
            double avg;
            /*for each questions, get the amount of respondents and the sum of answer indexes to calculate the average of each options*/
            if (respondents > 0) {
                avg = sum[q] / respondents;
            } else {
                avg = 0.0; /*if theres no respondents, average is 0*/
            }
            printf("%d. %s - %.2f\n", q + 1, questions[q], avg);
        }
    }

    return 0;
}

   