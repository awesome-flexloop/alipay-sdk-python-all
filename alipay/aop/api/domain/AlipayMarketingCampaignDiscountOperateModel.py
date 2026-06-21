#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DateAreaModel import DateAreaModel
from alipay.aop.api.domain.DiscountDstCampPrizeModel import DiscountDstCampPrizeModel
from alipay.aop.api.domain.DstCampRuleModel import DstCampRuleModel
from alipay.aop.api.domain.RandomDiscountDstCampPrizeModel import RandomDiscountDstCampPrizeModel
from alipay.aop.api.domain.ReduceDstCampPrizeModel import ReduceDstCampPrizeModel
from alipay.aop.api.domain.ReduceToDiscountDstCampPrizeModel import ReduceToDiscountDstCampPrizeModel
from alipay.aop.api.domain.ResetZeroDstCampPrizeModel import ResetZeroDstCampPrizeModel
from alipay.aop.api.domain.SingleDstCampPrizeModel import SingleDstCampPrizeModel
from alipay.aop.api.domain.StagedDiscountDstCampPrizeModel import StagedDiscountDstCampPrizeModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingCampaignDiscountOperateModel(AlipayModel):
    camp_code: Optional[str] = None
    camp_desc: Optional[str] = None
    camp_id: Optional[str] = None
    camp_name: Optional[str] = None
    camp_slogan: Optional[str] = None
    discount_dst_camp_prize_model: Optional[DiscountDstCampPrizeModel] = None
    dst_camp_rule_model: Optional[DstCampRuleModel] = None
    dst_camp_sub_time_model_list: Optional[List[DateAreaModel]] = None
    gmt_end: Optional[str] = None
    gmt_start: Optional[str] = None
    operate_type: Optional[str] = None
    prize_type: Optional[str] = None
    random_discount_dst_camp_prize_model: Optional[RandomDiscountDstCampPrizeModel] = None
    reduce_dst_camp_prize_model: Optional[ReduceDstCampPrizeModel] = None
    reduce_to_discount_dst_camp_prize_model: Optional[ReduceToDiscountDstCampPrizeModel] = None
    reset_zero_dst_camp_prize_model: Optional[ResetZeroDstCampPrizeModel] = None
    single_dst_camp_prize_model: Optional[SingleDstCampPrizeModel] = None
    staged_discount_dst_camp_prize_model: Optional[StagedDiscountDstCampPrizeModel] = None
