#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.YunTaskVoucherTemplateInfo import YunTaskVoucherTemplateInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PlanInfo(AlipayModel):
    logo: Optional[str] = None
    plan_id: Optional[str] = None
    plan_name: Optional[str] = None
    voucher_template_list: Optional[List[YunTaskVoucherTemplateInfo]] = None
