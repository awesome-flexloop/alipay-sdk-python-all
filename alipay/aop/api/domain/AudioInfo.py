#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AudioInfo(AlipayModel):
    end_time: Optional[str] = None
    file_name: Optional[str] = None
    file_url: Optional[str] = None
    start_time: Optional[str] = None
