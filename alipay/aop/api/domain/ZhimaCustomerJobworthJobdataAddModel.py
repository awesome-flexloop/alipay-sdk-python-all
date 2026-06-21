#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.JobWorthJobdata import JobWorthJobdata
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ZhimaCustomerJobworthJobdataAddModel(AlipayModel):
    cert_no: Optional[str] = None
    cert_type: Optional[str] = None
    conn_key: Optional[str] = None
    job_data_list: Optional[List[JobWorthJobdata]] = None
    open_id: Optional[str] = None
    user_id: Optional[str] = None
    user_name: Optional[str] = None
