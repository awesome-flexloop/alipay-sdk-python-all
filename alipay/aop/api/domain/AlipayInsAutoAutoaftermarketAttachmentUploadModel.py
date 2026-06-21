#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsAutoAutoaftermarketAttachmentUploadModel(AlipayModel):
    ant_biz_id: Optional[str] = None
    biz_type: Optional[str] = None
    extra: Optional[str] = None
    file_biz_code: Optional[str] = None
    file_content: Optional[str] = None
    file_name: Optional[str] = None
    file_store_type: Optional[str] = None
    file_type: Optional[str] = None
    out_biz_id: Optional[str] = None
    path: Optional[str] = None
    upload_time: Optional[str] = None
