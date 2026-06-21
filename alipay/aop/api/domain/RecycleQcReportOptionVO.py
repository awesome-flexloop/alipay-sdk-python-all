#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RecycleQcReportOptionVO(AlipayModel):
    defect_option: Optional[str] = None
    option_code: Optional[str] = None
    option_image_id_list: Optional[str] = None
    option_image_url_list: Optional[str] = None
    option_name: Optional[str] = None
