#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AppletTaskDisplayVO(AlipayModel):
    button_text: Optional[str] = None
    button_text_disabled: Optional[str] = None
    link: Optional[str] = None
    promo_link: Optional[str] = None
    tag_icon: Optional[str] = None
    tag_suffix: Optional[str] = None
    task_desc: Optional[str] = None
    task_icon: Optional[str] = None
    task_title: Optional[str] = None
