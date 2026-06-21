#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PrescriptionVO(AlipayModel):
    create_time: Optional[str] = None
    review_doc_name: Optional[str] = None
    review_reject_note: Optional[str] = None
    review_time: Optional[str] = None
    rx_code: Optional[str] = None
    rx_doc_name: Optional[str] = None
    rx_pdf: Optional[str] = None
    rx_picture: Optional[str] = None
    rx_status: Optional[str] = None
    update_time: Optional[str] = None
