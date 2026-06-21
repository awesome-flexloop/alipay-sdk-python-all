#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPassInstanceAddModel(AlipayModel):
    recognition_info: Optional[str] = None
    recognition_type: Optional[str] = None
    tpl_id: Optional[str] = None
    tpl_params: Optional[str] = None
