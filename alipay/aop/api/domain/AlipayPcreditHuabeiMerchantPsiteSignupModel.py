#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FqNumChargeInfo import FqNumChargeInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPcreditHuabeiMerchantPsiteSignupModel(AlipayModel):
    fq_num_charge_info: Optional[List[FqNumChargeInfo]] = None
    max_apply_amt: Optional[str] = None
    merchant_ids: Optional[str] = None
    min_apply_amt: Optional[str] = None
    out_request_no: Optional[str] = None
    plan_id: Optional[str] = None
