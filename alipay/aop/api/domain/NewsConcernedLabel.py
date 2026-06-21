#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NewsConcernedLabel(AlipayModel):
    label_code: Optional[str] = None
    label_name: Optional[str] = None
    label_show_name: Optional[str] = None
    label_type: Optional[str] = None
