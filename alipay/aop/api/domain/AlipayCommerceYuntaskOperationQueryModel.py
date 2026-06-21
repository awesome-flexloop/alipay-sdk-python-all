#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceYuntaskOperationQueryModel(AlipayModel):
    merchant_pid: Optional[str] = None
    page: Optional[str] = None
    page_size: Optional[str] = None
    task_template_id: Optional[str] = None
