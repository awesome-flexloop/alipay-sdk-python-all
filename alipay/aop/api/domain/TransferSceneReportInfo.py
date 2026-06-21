#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TransferSceneReportInfo(AlipayModel):
    info_content: Optional[str] = None
    info_type: Optional[str] = None
