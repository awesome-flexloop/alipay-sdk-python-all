#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZMGOObligationConfig(AlipayModel):
    benefit_url: Optional[str] = None
    obligation_amount: Optional[str] = None
    obligation_template: Optional[str] = None
    obligation_times: Optional[str] = None
    promise_type_desc: Optional[str] = None
    task_progress_redirect_schema: Optional[str] = None
