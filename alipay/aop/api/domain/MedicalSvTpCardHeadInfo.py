#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MedicalSvTpCardHeadInfo(AlipayModel):
    header_icon: Optional[str] = None
    header_title: Optional[str] = None
