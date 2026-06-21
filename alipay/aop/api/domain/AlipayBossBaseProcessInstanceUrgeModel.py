#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossBaseProcessInstanceUrgeModel(AlipayModel):
    code: Optional[str] = None
    msg_template: Optional[str] = None
    msg_type_list: Optional[str] = None
    puid: Optional[str] = None
    title: Optional[str] = None
