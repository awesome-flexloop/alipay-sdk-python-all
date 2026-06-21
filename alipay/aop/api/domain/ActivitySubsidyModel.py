#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ActivitySubsidyModel(AlipayModel):
    dec_activity_code: Optional[str] = None
    dec_fee_fq_rate_version: Optional[str] = None
    dec_fee_grade: Optional[str] = None
    install_num: Optional[str] = None
    user_fq_seller_percent: Optional[str] = None
