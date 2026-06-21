#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.UseDetail import UseDetail
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsAutoBenefitUseModel(AlipayModel):
    benefit_code: Optional[str] = None
    open_id: Optional[str] = None
    out_biz_no: Optional[str] = None
    use_detail: Optional[UseDetail] = None
    user_id: Optional[str] = None
