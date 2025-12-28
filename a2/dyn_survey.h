#ifndef _DYN_SURVEY_H_
#define _DYN_SURVEY_H_

#include <stdio.h>
#include <stddef.h>

#define MAX_LINE 9000

/* add your library includes, constants and typedefs here*/

/*demographic information*/
typedef struct Respondent{
    char *program;
    char *residence;
}Respondent;

/*1 person's response*/
typedef struct Response {
    Respondent demographic;
    int *answers;
}Response;

/*structure of the input*/
typedef struct Information {
    int print_freq, print_avg, print_demo;
    int num_ques;
    int num_opt;
    char **questions;
    char **options;
    int num_respondents;

    char **prog_values;
    int num_prog_values;
    char **res_values;
    int num_res_values;
}Information;

/*computed statictics*/
typedef struct Stats {
    int **counts; /*[num_ques][num_opt]*/
    double *sum_per_question; /*for average*/

    /*demograohic tallies*/
    char **prog_names;
    int *prog_counts;
    int num_progs;

    char **res_names;
    int *res_counts;
    int num_res;
}Stats;


#endif