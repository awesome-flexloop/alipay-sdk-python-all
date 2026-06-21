#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FileDTO import FileDTO
from alipay.aop.api.domain.OuDTO import OuDTO
from alipay.aop.api.domain.PersonDTO import PersonDTO
from alipay.aop.api.domain.RcvLineResultOutDTO import RcvLineResultOutDTO
from alipay.aop.api.domain.SupplierDTO import SupplierDTO
from alipay.aop.api.domain.WorkflowLogDTO import WorkflowLogDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RcvDto(AlipayModel):
    company: Optional[OuDTO] = None
    credit_note: Optional[str] = None
    execute_amount: Optional[str] = None
    files: Optional[List[FileDTO]] = None
    finish_date: Optional[str] = None
    instance_id: Optional[str] = None
    is_allow_modify: Optional[str] = None
    po_number: Optional[str] = None
    rcv_description: Optional[str] = None
    rcv_detail_url: Optional[str] = None
    rcv_head_id: Optional[str] = None
    rcv_shipment_lines: Optional[List[RcvLineResultOutDTO]] = None
    rcv_status: Optional[str] = None
    rcv_status_code: Optional[str] = None
    rcv_type: Optional[str] = None
    rcv_umber: Optional[str] = None
    received_amount: Optional[str] = None
    receiver: Optional[PersonDTO] = None
    supplier_dto: Optional[SupplierDTO] = None
    workflow_logs: Optional[WorkflowLogDTO] = None
