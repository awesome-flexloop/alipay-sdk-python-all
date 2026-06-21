#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ApplyBasicInfo import ApplyBasicInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainDefinInsuranceApplyCreateModel(AlipayModel):
    apply_basic_info: Optional[ApplyBasicInfo] = None
    business_code: Optional[str] = None
    parm: Optional[str] = None
    pdt_mkt_code: Optional[str] = None
    platform_access_type: Optional[str] = None
    platform_code: Optional[str] = None
    product_code: Optional[str] = None
    subject_information: Optional[str] = None
    trade_no: Optional[str] = None
