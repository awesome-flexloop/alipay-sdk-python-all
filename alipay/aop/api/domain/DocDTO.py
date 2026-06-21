#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DocDTO(AlipayModel):
    city_code: Optional[str] = None
    doc_file_id: Optional[str] = None
    doc_title: Optional[str] = None
    doc_type: Optional[str] = None
    out_doc_id: Optional[str] = None
    run_status: Optional[str] = None
