#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class McardTemplateBenefitQuery(AlipayModel):
    benefit_desc: Optional[str] = None
    benefit_id: Optional[str] = None
    end_date: Optional[str] = None
    ext_info: Optional[str] = None
    start_date: Optional[str] = None
    template_id: Optional[str] = None
    title: Optional[str] = None
