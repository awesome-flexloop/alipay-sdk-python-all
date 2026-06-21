#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceYuntaskWhiteuserCreateModel(AlipayModel):
    name: Optional[str] = None
    operate_open_id: Optional[str] = None
    operate_user_id: Optional[str] = None
    task_template_id: Optional[str] = None
    white_phone: Optional[str] = None
    white_type: Optional[str] = None
