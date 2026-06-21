#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.DiscountDstCampPrizeModel import DiscountDstCampPrizeModel
from alipay.aop.api.domain.ReduceDstCampPrizeModel import ReduceDstCampPrizeModel
from alipay.aop.api.domain.ReduceToAmtDstCampPrizeModel import ReduceToAmtDstCampPrizeModel
from alipay.aop.api.domain.SingleDstCampPrizeModel import SingleDstCampPrizeModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DiscountRateModel(AlipayModel):
    discount_dst_camp_prize_model: Optional[DiscountDstCampPrizeModel] = None
    lower_trade_fee: Optional[str] = None
    prize_type: Optional[str] = None
    reduce_dst_camp_prize_model: Optional[ReduceDstCampPrizeModel] = None
    reduce_to_amt_dst_camp_prize_model: Optional[ReduceToAmtDstCampPrizeModel] = None
    single_dst_camp_prize_model: Optional[SingleDstCampPrizeModel] = None
    upper_trade_fee: Optional[str] = None
