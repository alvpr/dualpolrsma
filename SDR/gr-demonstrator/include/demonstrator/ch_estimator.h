/* -*- c++ -*- */
/*
 * Copyright 2024 gr-demonstrator author.
 *
 * SPDX-License-Identifier: GPL-3.0-or-later
 */

#ifndef INCLUDED_DEMONSTRATOR_CH_ESTIMATOR_H
#define INCLUDED_DEMONSTRATOR_CH_ESTIMATOR_H

#include <gnuradio/sync_block.h>
#include <demonstrator/api.h>

namespace gr {
namespace demonstrator {

/*!
 * \brief <+description of block+>
 * \ingroup demonstrator
 *
 */
class DEMONSTRATOR_API ch_estimator : virtual public gr::sync_block
{
public:
    typedef std::shared_ptr<ch_estimator> sptr;

    /*!
     * \brief Return a shared_ptr to a new instance of demonstrator::ch_estimator.
     *
     * To avoid accidental use of raw pointers, demonstrator::ch_estimator's
     * constructor is in a private implementation
     * class. demonstrator::ch_estimator::make is the public interface for
     * creating new instances.
     */
    static sptr make(gr_complex x, float length, float length_init);
};

} // namespace demonstrator
} // namespace gr

#endif /* INCLUDED_DEMONSTRATOR_CH_ESTIMATOR_H */
