#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class NiukeExamCallbackRequest(AlipayModel):
    category_scores: Optional[str] = None
    is_cheated: Optional[str] = None
    key: Optional[str] = None
    paper_id: Optional[str] = None
    paper_name: Optional[str] = None
    paper_score: Optional[str] = None
    result_pdf_url: Optional[str] = None
    score: Optional[str] = None
    status: Optional[str] = None
    test_finish_time: Optional[str] = None
    test_start_time: Optional[str] = None
