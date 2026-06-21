#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleQcReportResult(AlipayModel):
    defect_option: Optional[str] = None
    image_id_list: Optional[str] = None
    option_code: Optional[str] = None
    text: Optional[str] = None
