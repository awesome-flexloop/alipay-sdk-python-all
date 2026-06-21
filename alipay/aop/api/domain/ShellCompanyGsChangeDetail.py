#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ShellCompanyGsChangeDetail(AlipayModel):
    after_content: Optional[str] = None
    before_content: Optional[str] = None
    change_type: Optional[str] = None
    description: Optional[str] = None
    title: Optional[str] = None
    update_time: Optional[str] = None
