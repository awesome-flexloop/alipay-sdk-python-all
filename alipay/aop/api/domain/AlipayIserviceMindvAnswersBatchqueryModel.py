#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceMindvAnswersBatchqueryModel(AlipayModel):
    job_id: Optional[str] = None
    page_num: Optional[str] = None
    per_page_size: Optional[str] = None
    snapshot_id: Optional[str] = None
    user_id: Optional[str] = None
    user_type: Optional[str] = None
