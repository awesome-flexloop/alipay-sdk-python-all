#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceYuntaskPointinstructionQueryModel(AlipayModel):
    hunter_id: Optional[str] = None
    hunter_open_id: Optional[str] = None
    instruction_id: Optional[str] = None
    merchant_pid: Optional[str] = None
    page: Optional[str] = None
    page_size: Optional[str] = None
    task_id: Optional[str] = None
