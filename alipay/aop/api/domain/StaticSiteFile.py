#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class StaticSiteFile(AlipayModel):
    file_id: Optional[str] = None
    file_name: Optional[str] = None
    last_modified: Optional[str] = None
    size: Optional[str] = None
    status: Optional[str] = None
