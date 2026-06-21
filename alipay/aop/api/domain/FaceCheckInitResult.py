#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FaceCheckInitResult(AlipayModel):
    verify_biz_no: Optional[str] = None
    verify_id: Optional[str] = None
    verify_url: Optional[str] = None
