#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.SubButton import SubButton
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ButtonObject(AlipayModel):
    action_param: Optional[str] = None
    action_type: Optional[str] = None
    icon: Optional[str] = None
    name: Optional[str] = None
    sub_button: Optional[List[SubButton]] = None
