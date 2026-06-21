#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NotaryFileVO(AlipayModel):
    file_addr: Optional[str] = None
    file_name: Optional[str] = None
    file_uniq_id: Optional[str] = None
