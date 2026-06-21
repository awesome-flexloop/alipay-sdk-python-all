#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoMycarDialogonlineAnswerPushModel(AlipayModel):
    answer_content: Optional[str] = None
    answer_id: Optional[str] = None
    answer_logo: Optional[str] = None
    answer_name: Optional[str] = None
    answer_pic: Optional[str] = None
    answer_time: Optional[str] = None
    answer_type: Optional[str] = None
    content_type: Optional[str] = None
    question_id: Optional[str] = None
