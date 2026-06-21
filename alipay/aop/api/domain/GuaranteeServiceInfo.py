#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.GuaranteeService import GuaranteeService
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class GuaranteeServiceInfo(AlipayModel):
    basic_guarantee: Optional[GuaranteeService] = None
    more_services: Optional[List[GuaranteeService]] = None
    rule_detail_page_url: Optional[str] = None
    rule_text: Optional[str] = None
