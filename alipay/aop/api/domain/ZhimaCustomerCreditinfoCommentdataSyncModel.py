#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCustomerCreditinfoCommentdataSyncModel(AlipayModel):
    comment_desc: Optional[str] = None
    comment_no: Optional[str] = None
    comment_source: Optional[str] = None
    comment_tag: Optional[str] = None
    has_real_label: Optional[str] = None
    out_agreement_no: Optional[str] = None
    real_label: Optional[str] = None
    user_score: Optional[str] = None
