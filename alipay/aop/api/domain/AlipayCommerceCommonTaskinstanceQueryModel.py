#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceCommonTaskinstanceQueryModel(AlipayModel):
    hunter_id: Optional[str] = None
    hunter_open_id: Optional[str] = None
    merchant_pid: Optional[str] = None
    task_instance_id: Optional[str] = None
    task_template_id: Optional[str] = None
