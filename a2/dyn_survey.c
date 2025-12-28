/* dyn_survey.c */

#include <stdio.h>
#include <stdlib.h>
#include "dyn_survey.h"
#include "input_handling.h"
#include "processing.h"
#include "output.h"

int main(void) {
    Information info;
    Response *responses = read_input(stdin, &info);
    if (responses == NULL) {
        return 0;
    }

    Stats stats;
    init_stats(&info, &stats);
    accumulate(&info, responses, &stats);

    print_report(&info, &stats);
    
    free_stats(&info, &stats);
    free_responses(responses, info.num_respondents);
    free_info(&info);
    
    return 0;
}