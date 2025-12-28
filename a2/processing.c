/* processing.c */
#include "processing.h"
#include "emalloc.h"
#include <string.h>
#include <stdlib.h>

void init_stats(Information *info, Stats *stats) {
    int ques_index, opt_index;

    /*allocate the question and option counts grid and initialize it*/
    stats->counts = emalloc(sizeof(int*) * (size_t)info->num_ques);
    ques_index = 0;
    while (ques_index < info->num_ques) {
        stats->counts[ques_index] = emalloc(sizeof(int) * (size_t)info->num_opt);
        opt_index = 0;
        while (opt_index < info->num_opt) {
            stats->counts[ques_index][opt_index] = 0;
            opt_index = opt_index + 1;
        }
        ques_index = ques_index + 1;
    }

    /*allocate the per-question sums and initialize them*/
    stats->sum_per_question = emalloc(sizeof(double) * (size_t)info->num_ques);
    ques_index = 0;
    while (ques_index < info->num_ques) {
        stats->sum_per_question[ques_index] = 0.0;
        ques_index = ques_index + 1;
    }
    
    stats->prog_names = NULL;
    stats->prog_counts = NULL;
    stats->num_progs = 0;

    stats->res_names = NULL;
    stats->res_counts = NULL;
    stats->num_res = 0;
}

void accumulate(Information *info, Response *responses, Stats *stats) {
    int res_index, ques_index;
    
    /*use the input's ordered lists to size our count arrays*/
    stats->num_progs = info->num_prog_values;
    stats->prog_names = NULL;
    stats->prog_counts = emalloc(sizeof(int) * (size_t)stats->num_progs);

    int i = 0;
    while (i < stats->num_progs) {
        stats->prog_counts[i] = 0;
        i++;
    }

    stats->num_res = info->num_res_values;
    stats->res_names = NULL;
    stats->res_counts = emalloc(sizeof(int) * (size_t)stats->num_res);

    int k = 0;
    while (k < stats->num_res) {
        stats->res_counts[k] = 0;
        k++;;
    }

    /*go through each respondent and tally*/
    res_index = 0;
    while (res_index < info->num_respondents) {
        /*find programs index*/
        int prog_index = -1;
        int i = 0;
        while (i  < info->num_prog_values) {
            if (strcmp(info->prog_values[i], responses[res_index].demographic.program) == 0) {
                prog_index = i;
                break;
            }
            i++;;
        }
        if (prog_index >= 0 && prog_index < stats->num_progs) {
            stats->prog_counts[prog_index] = stats->prog_counts[prog_index] + 1;
        }
        /*find residence's index*/
        int residence_index = -1;
        int k = 0;
        while (k < info->num_res_values) {
            if (strcmp(info->res_values[k], responses[res_index].demographic.residence) == 0) {
                residence_index = k;
                break;
            }
            k++;
        }
        if (residence_index >= 0 && residence_index < stats->num_res) {
            stats->res_counts[residence_index] = stats->res_counts[residence_index] + 1;
        }

        /*tally answers for each question*/
        ques_index = 0;
        while (ques_index < info->num_ques) {
            int value = responses[res_index].answers[ques_index];
            if (value >= 1 && value <= info->num_opt) {
                stats->counts[ques_index][value-1] = stats->counts[ques_index][value-1] + 1;
                stats->sum_per_question[ques_index] = stats->sum_per_question[ques_index] + (double)value;
            }
            ques_index = ques_index + 1;
        }
        res_index = res_index + 1;
    }
}

void free_stats(Information *info, Stats *stats) {
    int ques_index;

    /*free counts grid*/
    if (stats->counts != NULL) {
        ques_index = 0;
        while (ques_index < info->num_ques) {
            free(stats->counts[ques_index]);
            ques_index++;
        }
        free(stats->counts);
    }

    /*free sums array*/
    if (stats->sum_per_question != NULL) {
        free(stats->sum_per_question);
    }

}

/*free everything stored in info*/
void free_info(Information *info) {
    int i;

    if (info->questions != NULL) {
        i = 0;
        while (i < info->num_ques) {
            free(info->questions[i]);
            i++;
        }
        free(info->questions);
    }

    if (info->options != NULL) {
        i = 0;
        while (i < info->num_opt) {
            free(info->options[i]);
            i++;
        }
        free(info->options);
    }

    if (info->prog_values != NULL) {
        i = 0;
        while (i < info->num_prog_values) {
            free(info->prog_values[i]);
            i++;
        }
        free(info->prog_values);
    }

    if (info->res_values != NULL) {
        i = 0;
        while (i < info->num_res_values) {
            free(info->res_values[i]);
            i++;
        }
        free(info->res_values);
    }
}

/*free the array of responses*/
void free_responses(Response *responses, int num_responses) {
    int i;
    if (responses == NULL) {
        return;
    }
    i = 0;
    while (i < num_responses) {
        free(responses[i].demographic.program);
        free(responses[i].demographic.residence);
        free(responses[i].answers);
        i = i + 1;
    }
    free(responses);
}
