#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FileInfo(AlipayModel):
    biz_label: Optional[str] = None
    data_transmission_method: Optional[str] = None
    data_type: Optional[str] = None
    file_biz_type: Optional[str] = None
    file_url: Optional[str] = None
    origin_file_id: Optional[str] = None
