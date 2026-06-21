#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OpenPromoPrizeDimension import OpenPromoPrizeDimension
from alipay.aop.api.domain.OpenPromoPrizeRelativeTime import OpenPromoPrizeRelativeTime
from alipay.aop.api.domain.PrizeCustomMenu import PrizeCustomMenu
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenPromoPrize(AlipayModel):
    prize_base_rule_amount: Optional[str] = None
    prize_custom_menu: Optional[List[PrizeCustomMenu]] = None
    prize_desc: Optional[str] = None
    prize_detail_img: Optional[str] = None
    prize_dimension_time: Optional[List[OpenPromoPrizeDimension]] = None
    prize_end_time: Optional[str] = None
    prize_logo: Optional[str] = None
    prize_name: Optional[str] = None
    prize_relative_time: Optional[OpenPromoPrizeRelativeTime] = None
    prize_start_time: Optional[str] = None
    prize_subtitle: Optional[str] = None
    prize_suitable_shops: Optional[str] = None
    prize_template_end_time: Optional[str] = None
    prize_template_start_time: Optional[str] = None
    prize_terms: Optional[str] = None
    prize_type: Optional[str] = None
    prize_worth_amount: Optional[str] = None
