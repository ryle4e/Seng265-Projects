/* output.c */
#include "output.h"
#include "input_handling.h"
#include "emalloc.h"
#include <stdio.h>

void print_report(Information *info, Stats *stats) {
    printf("ECS Student Survey\n");
    printf("SURVEY RESPONSE STATISTICS\n\n");
    printf("NUMBER OF RESPONDENTS: %d\n\n", info->num_respondents);
    
    /*frequencies per question*/
    if (info->print_freq) {
        printf("#####\n");
        printf("FOR EACH QUESTION/ASSERTION BELOW, RELATIVE PERCENTUAL FREQUENCIES ARE COMPUTED FOR EACH LEVEL OF AGREEMENT\n\n");
        for (int q = 0; q < info->num_ques; q++){
            printf("%d. %s\n", q+1, info->questions[q]);
            for (int k = 0; k < info->num_opt; k++) {
                printf("%.2f: %s\n", percentage(stats->counts[q][k], info->num_respondents), info->options[k]);
            }
            /*blank line between questions*/
            if (q<info->num_ques - 1) {
                printf("\n");
            }
        }
        /*one blank line if next section is required*/
        if (info->print_avg || info->print_demo) {
            printf("\n");
        }
    }

    /*averages per question*/
    if (info->print_avg) {
        printf("#####\n");
        printf("FOR EACH QUESTION/ASSERTION BELOW, THE AVERAGE RESPONSE IS SHOWN (FROM 1-DISAGREEMENT TO 4-AGREEMENT)\n\n");
        for (int q = 0; q < info->num_ques; q++) {
            double avg;
            if (info->num_respondents > 0) {
                avg = stats->sum_per_question[q] / (double)info->num_respondents;
            }else {
                avg = 0.0;
            }
            printf("%d. %s - %.2f\n", q+1, info->questions[q], avg);
        }
        /*one blank line if next section is required*/
        if (info->print_demo) {
            printf("\n");
        }
    }

    /*demographic frequencies*/
    if (info->print_demo) {
        printf("#####\n");
        printf("FOR EACH DEMOGRAPHIC CATEGORY BELOW, RELATIVE PERCENTUAL FREQUENCIES ARE COMPUTED FOR EACH ATTRIBUTE VALUE\n\n");
        /*program*/
        printf("UNDERGRADUATE PROGRAM\n");
        for (int i = 0; i < stats->num_progs; i++) {
            printf("%.2f: %s\n", percentage(stats->prog_counts[i], info->num_respondents), info->prog_values[i]);
        }
        printf("\n");

        /*residence*/
        printf("RESIDENCE STATUS\n");
        for (int i = 0; i < stats->num_res; i++) {
            printf("%.2f: %s\n", percentage(stats->res_counts[i], info->num_respondents), info->res_values[i]);
        };
    }
}
