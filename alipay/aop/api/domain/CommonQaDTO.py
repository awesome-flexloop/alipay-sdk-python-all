#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CommonQaDTO(AlipayModel):
    city_code: Optional[str] = None
    content: Optional[str] = None
    out_faq_id: Optional[str] = None
    report_department: Optional[str] = None
    run_status: Optional[str] = None
    title: Optional[str] = None
