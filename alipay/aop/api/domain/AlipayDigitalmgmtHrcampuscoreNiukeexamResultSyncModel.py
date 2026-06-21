#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.NiukeExamCallbackRequest import NiukeExamCallbackRequest
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtHrcampuscoreNiukeexamResultSyncModel(AlipayModel):
    niuke_exam_callback_request: Optional[NiukeExamCallbackRequest] = None
