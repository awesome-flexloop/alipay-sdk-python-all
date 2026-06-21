#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DetectCheckLabel import DetectCheckLabel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InfoSecAnalyzeSyncResult(AlipayModel):
    data_id: Optional[str] = None
    detect_check_labels: Optional[List[DetectCheckLabel]] = None
    suggestion: Optional[str] = None
    task_id: Optional[str] = None
