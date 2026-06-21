#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.RecruitEnrollMerchant import RecruitEnrollMerchant
from alipay.aop.api.domain.RecruitMaterial import RecruitMaterial
from alipay.aop.api.domain.RecruitMiniApp import RecruitMiniApp
from alipay.aop.api.domain.RecruitVoucher import RecruitVoucher
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecruitEnrollInfo(AlipayModel):
    cities: Optional[str] = None
    enroll_merchant: Optional[RecruitEnrollMerchant] = None
    materials: Optional[List[RecruitMaterial]] = None
    mini_apps: Optional[List[RecruitMiniApp]] = None
    vouchers: Optional[List[RecruitVoucher]] = None
