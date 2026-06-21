#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaOpenAppKolReportQueryModel(AlipayModel):
    corp_name: Optional[str] = None
    end_date: Optional[str] = None
    search_word: Optional[str] = None
    start_date: Optional[str] = None
