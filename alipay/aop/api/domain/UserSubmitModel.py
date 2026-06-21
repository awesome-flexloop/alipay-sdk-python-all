#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AnswerModel import AnswerModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserSubmitModel(AlipayModel):
    answers: Optional[List[AnswerModel]] = None
    gmt_submit: Optional[str] = None
    job_id: Optional[str] = None
    referrer: Optional[str] = None
    score: Optional[str] = None
    snapshot_id: Optional[str] = None
    submit_id: Optional[str] = None
    user_id: Optional[str] = None
    user_type: Optional[str] = None
