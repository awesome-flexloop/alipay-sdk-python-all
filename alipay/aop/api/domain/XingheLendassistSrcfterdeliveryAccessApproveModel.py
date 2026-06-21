#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class XingheLendassistSrcfterdeliveryAccessApproveModel(AlipayModel):
    collection_flag: Optional[str] = None
    collector_id_card: Optional[str] = None
    collector_name: Optional[str] = None
    collector_phone: Optional[str] = None
    credit_apply_no: Optional[str] = None
    ip_id: Optional[str] = None
    out_bsn_no: Optional[str] = None
    prod_code: Optional[str] = None
    receipt_con_file_id: Optional[str] = None
    user_id_card: Optional[str] = None
    user_name: Optional[str] = None
    user_phone: Optional[str] = None
