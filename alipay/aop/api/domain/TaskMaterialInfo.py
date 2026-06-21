#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TaskMaterialInfo(AlipayModel):
    button_text_award: Optional[str] = None
    button_text_done: Optional[str] = None
    button_text_signup: Optional[str] = None
    icon: Optional[str] = None
    link: Optional[str] = None
    sub_title: Optional[str] = None
    title: Optional[str] = None
