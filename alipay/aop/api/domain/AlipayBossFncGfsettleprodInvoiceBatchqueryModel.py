#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossFncGfsettleprodInvoiceBatchqueryModel(AlipayModel):
    business_identify_ids: Optional[str] = None
    buyer_inst_id_list: Optional[str] = None
    invoice_auth_date_begin: Optional[str] = None
    invoice_auth_date_end: Optional[str] = None
    invoice_code: Optional[str] = None
    invoice_date_begin: Optional[str] = None
    invoice_date_end: Optional[str] = None
    invoice_id_list: Optional[str] = None
    invoice_input_date_begin: Optional[str] = None
    invoice_input_date_end: Optional[str] = None
    invoice_no: Optional[str] = None
    invoice_receive_date_begin: Optional[str] = None
    invoice_receive_date_end: Optional[str] = None
    invoice_status_list: Optional[str] = None
    invoice_type_list: Optional[str] = None
    kp_no: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    seller_ip_role_ids: Optional[str] = None
