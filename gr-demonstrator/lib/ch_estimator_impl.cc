/* -*- c++ -*- */
/*
 * Copyright 2024 gr-demonstrator author.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#include "ch_estimator_impl.h"
#include <gnuradio/io_signature.h>
#include <cmath> // for std::arg

namespace gr {
namespace demonstrator {

using output_type = float;
ch_estimator::sptr ch_estimator::make(gr_complex x, float length, float length_init)
{
    return gnuradio::make_block_sptr<ch_estimator_impl>(x, length, length_init);
}


/*
 * The private constructor
 */
ch_estimator_impl::ch_estimator_impl(gr_complex x, float length, float length_init)
    : gr::sync_block("ch_estimator",
                     gr::io_signature::make(1 , 1 , sizeof(gr_complex)),
                     gr::io_signature::make(0 , 0 , 0)),
                     d_x(x),
                     d_length((length)), 
                     d_length_init(int(length_init)),
                     d_counter(0),
                     d_acum(0),
                     d_run(false)
{
}

/*
 * Our virtual destructor.
 */
ch_estimator_impl::~ch_estimator_impl() {}

void ch_estimator_impl::estimation(gr_complex sample){
    d_counter++;

    if (!d_run){
        if (d_counter >= d_length_init){
            d_counter = 0;
            d_run = true;
        }
        return;
    }

    gr_complex  received_symbol = sample;
    d_acum += sample/d_x;

    if (d_counter >= d_length){
        d_counter = 0;
        gr_complex h_estimated = d_acum/d_length;
        d_acum = 0;
        std::cout << "Ch. Estimation: " << h_estimated.real() << "+ " << h_estimated.imag()<< "j (" << std::arg(h_estimated)*(180.0 / M_PI) <<")\n";
    }
}

int ch_estimator_impl::work(int noutput_items,
                            gr_vector_const_void_star& input_items,
                            gr_vector_void_star& output_items)
{
    const gr_complex* in = (const gr_complex*)input_items[0];

    for (int i; i < noutput_items; i++){
        estimation(in[i]);
    }

    return noutput_items;
}

} /* namespace demonstrator */
} /* namespace gr */
