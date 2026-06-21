#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.CollaborateTaskCompleteContent import CollaborateTaskCompleteContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderCollaborateTaskCompleteModel(AlipayModel):
    biz_time: Optional[str] = None
    contents: Optional[List[CollaborateTaskCompleteContent]] = None
    out_biz_no: Optional[str] = None
    task_no: Optional[str] = None
