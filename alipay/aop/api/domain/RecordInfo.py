#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecordInfo(AlipayModel):
    conf_duration: Optional[str] = None
    duration: Optional[str] = None
    file_size: Optional[str] = None
    id: Optional[str] = None
    record_title: Optional[str] = None
    url: Optional[str] = None
