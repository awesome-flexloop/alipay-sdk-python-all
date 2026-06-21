#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FileDTO import FileDTO
from alipay.aop.api.domain.LinkDTO import LinkDTO
from alipay.aop.api.domain.RcvApproverDto import RcvApproverDto
from alipay.aop.api.domain.RcvLineDto import RcvLineDto
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RcvCreateDto(AlipayModel):
    duplicate_approver: Optional[RcvApproverDto] = None
    files: Optional[List[FileDTO]] = None
    interface_source_code: Optional[str] = None
    po_number: Optional[str] = None
    rcv_description: Optional[str] = None
    rcv_number: Optional[str] = None
    rcv_shipment_lines: Optional[List[RcvLineDto]] = None
    source_bill_nos: Optional[str] = None
    source_bills: Optional[List[LinkDTO]] = None
    status: Optional[str] = None
    unique_id: Optional[str] = None
