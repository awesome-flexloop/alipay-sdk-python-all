#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducateCheckinRuleBatchqueryModel(AlipayModel):
    enable_status: Optional[str] = None
    inst_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    rule_name: Optional[str] = None
    rule_type: Optional[str] = None
