#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CustomActivityContentVO(AlipayModel):
    action_name: Optional[str] = None
    action_url: Optional[str] = None
    desc: Optional[str] = None
    image_id: Optional[str] = None
    title: Optional[str] = None
