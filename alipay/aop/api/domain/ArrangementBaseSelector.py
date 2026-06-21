#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ArrangementBaseSelector(AlipayModel):
    ar_statuses: Optional[str] = None
    mark_type: Optional[str] = None
    pd_codes: Optional[str] = None
    pd_marks: Optional[str] = None
    select_pd_mark: Optional[str] = None
    select_pd_name: Optional[str] = None
