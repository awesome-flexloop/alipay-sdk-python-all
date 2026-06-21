#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FileBriefInfo(AlipayModel):
    file_id: Optional[str] = None
    file_name: Optional[str] = None
    file_status: Optional[str] = None
    gmt_create: Optional[str] = None
    gmt_modified: Optional[str] = None
