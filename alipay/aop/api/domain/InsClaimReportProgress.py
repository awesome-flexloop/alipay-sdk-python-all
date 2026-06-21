#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InsClaimReportProgress(AlipayModel):
    progress_update_content: Optional[str] = None
    progress_update_time: Optional[str] = None
    status: Optional[str] = None
