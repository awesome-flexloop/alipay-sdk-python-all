#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceYuntaskConfirmModel(AlipayModel):
    funder_id: Optional[str] = None
    funder_type: Optional[str] = None
    operate_open_id: Optional[str] = None
    operate_user_id: Optional[str] = None
    owner_pid: Optional[str] = None
    task_template_id: Optional[str] = None
