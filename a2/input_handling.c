/* input_handling.c */
#include "input_handling.h"
#include "emalloc.h"
#include <string.h>
#include <ctype.h>
#include <stdlib.h>

/*remove trailing empty lines*/
static void strip_newline(char *s) {
    size_t n = strlen(s);
    while (n && (s[n-1]=='\n' || s[n-1]=='\r')) {
        s[--n] = '\0';
    }
}

/*trim spaces/tabs on both ends*/
static char *trim(char *s) {
    char *start = s;
    while (*start && isspace(*start)) {
        start++;
    }
    if (start != s) {
        memmove(s, start, strlen(start) + 1);
    }
    size_t n = strlen(s);
    while (n && isspace(s[n-1])) {
        s[--n] = '\0';
    }
    return s;
}

/*read non-empty, non-comment lines and trimp them*/
static int next_line(FILE *input, char *buffer, int capacity) {
    while (fgets(buffer, capacity, input)) {
        strip_newline(buffer);
        trim(buffer);
        if (buffer[0] == '\0' || buffer[0] == '#') {
            continue;
        }
        return 1;
    }
    return 0;
}

/*split a string by delimeters*/
static char **split(char *s, char delim, int *token_counts) {
    int capacity = 8;
    int used = 0;
    char **arr = emalloc(sizeof(char*)*(size_t)capacity);
    char *start = s; /*start of current token*/
    char *scan = s; /*scan pointer to traverse through the tokens*/
    for (;; scan++) {
        if (*scan == delim || *scan == '\0') {
            size_t length = (size_t)(scan - start);
            char *tok = emalloc(length + 1); /*copy token into heap string*/
            if (length > 0) {
                strncpy(tok, start,length);
            }
            tok[length] = '\0';
            trim(tok);
            if (used == capacity) { /*append to array*/
                int new_capacity = capacity * 2;
                arr = realloc(arr, sizeof(char*) * (size_t)new_capacity);
                capacity = new_capacity;
            }
            arr[used] = tok;
            used = used + 1;
            if (*scan == '\0') {
                break; /*last token*/
            }
            start = scan + 1; /*next token starts after delimeter*/
        }
    }
    *token_counts = used;
    return arr;
}

/*make a heap copy of a token*/
static char *dup_tok(char *s) {
    size_t n = strlen(s);
    char *p = emalloc(n+1);
    strncpy(p, s, n);
    p[n] = '\0';
    return p;
}

double percentage(int part, int total) {
    if (total > 0) {
        return 100.0 * (double)part / (double)total;
    }else {
        return 0.0;
    }
}

Response *read_input(FILE *input, Information *info) {
    char line[MAX_LINE];
    
    /*bits*/
    if (!next_line(input, line, sizeof(line))) {
        return 0;
    }
    /*initiaalize*/
    info->print_freq = 0;
    info->print_avg  = 0;
    info->print_demo = 0;

    int num_bits = 0;
    char **bits = split(line, ',', &num_bits);

    /*set to 1 if not 0*/
    if (num_bits > 0 && atoi(bits[0]) != 0) {
        info->print_freq = 1;
    }
    if (num_bits > 1 && atoi(bits[1]) != 0) {
        info->print_avg  = 1;
    }
    if (num_bits > 2 && atoi(bits[2]) != 0) {
        info->print_demo = 1;
    }
    for (int i = 0; i < num_bits; i++) {
        free(bits[i]);
    }
    free(bits);

    /*available programs*/
    if (!next_line(input, line, sizeof(line))) {
        return NULL;
    }
    info->prog_values = split(line, ',', &info->num_prog_values);

    /*available residences*/
    if (!next_line(input, line, sizeof(line))) {
        return NULL;
    }
    info->res_values = split(line, ',', &info->num_res_values);

    /*questions*/
    if (!next_line(input, line, sizeof(line))) {
        return NULL;
    }
    info->questions = split(line, ';', &info->num_ques);

    /*options*/
    if (!next_line(input, line, sizeof(line))) {
        return NULL;
    }
    info->options = split(line, ',', &info->num_opt);

    /*number of respondents*/
    if (!next_line(input, line, sizeof(line))) {
        return NULL;
    }
    trim(line);
    info->num_respondents = atoi(line);

    /*responses*/
    Response *responses = emalloc(sizeof(Response) * (size_t)info->num_respondents);

    for (int respondent_index = 0; respondent_index < info->num_respondents; respondent_index++) {
        if (!next_line(input, line, (int)sizeof(line))) {
            info->num_respondents = respondent_index;
            break;
        }

        /*program*/
        char *tok = strtok(line, ",");
        if (tok != NULL) {
            tok = trim(tok);
        }else {
            tok = "";
        }
        responses[respondent_index].demographic.program = dup_tok(tok);

        /*residence*/
        tok = strtok(NULL, ",");
        if (tok != NULL) {
            tok = trim(tok);
        }else {
            tok = "";
        }
        responses[respondent_index].demographic.residence = dup_tok(tok);

        /*answers for each questions*/
        responses[respondent_index].answers = emalloc(sizeof(int) * info->num_ques);
        for (int question_index = 0; question_index < info->num_ques; question_index++) {
            tok = strtok(NULL, ",");
            if (tok != NULL) {
                tok = trim(tok);
            }else {
                tok = "";
            }
            responses[respondent_index].answers[question_index] = 0;
            for (int option_index = 0; option_index < info->num_opt; option_index++) {
                if (strcmp(tok, info->options[option_index])==0) {
                    responses[respondent_index].answers[question_index] = option_index + 1;
                    break;
                }
            }
        }
    }
    return responses;
}
