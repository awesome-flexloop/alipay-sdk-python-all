#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShopScoreResultInfoDTO(AlipayModel):
    cat_sale_score: Optional[str] = None
    cat_trd_amt_per_trd_score: Optional[str] = None
    home_user_score: Optional[str] = None
    poi_sale_score: Optional[str] = None
    resident_user_score: Optional[str] = None
    trd_amt_per_trd_score: Optional[str] = None
    work_user_score: Optional[str] = None
