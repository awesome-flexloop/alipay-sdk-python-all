#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SignedFileInfo(AlipayModel):
    expired_time: Optional[str] = None
    file_name: Optional[str] = None
    file_type: Optional[str] = None
    file_url: Optional[str] = None
    gmt_time: Optional[str] = None
    inner_data_id: Optional[str] = None
    out_data_id: Optional[str] = None
    signed_data: Optional[str] = None
    source_type: Optional[str] = None
