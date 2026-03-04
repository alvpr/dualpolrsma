/* -*- c++ -*- */
/*
 * Copyright 2024 gr-demonstrator author.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#ifndef INCLUDED_DEMONSTRATOR_CH_ESTIMATOR_IMPL_H
#define INCLUDED_DEMONSTRATOR_CH_ESTIMATOR_IMPL_H

#include <demonstrator/ch_estimator.h>

namespace gr {
namespace demonstrator {

class ch_estimator_impl : public ch_estimator
{
private:
    gr_complex d_x;
    float d_length;
    int d_length_init;
    void estimation(gr_complex sample);
    int d_counter;
    gr_complex d_acum;
    bool d_run;

public:
    ch_estimator_impl(gr_complex x, float length, float length_init);
    ~ch_estimator_impl();

    // Where all the action really happens
    int work(int noutput_items,
             gr_vector_const_void_star& input_items,
             gr_vector_void_star& output_items);
};

} // namespace demonstrator
} // namespace gr

#endif /* INCLUDED_DEMONSTRATOR_CH_ESTIMATOR_IMPL_H */
