#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.FreightFlowSpdbSpecParams import FreightFlowSpdbSpecParams
from alipay.aop.api.domain.FreigtFlowSpdbBizSeqNo import FreigtFlowSpdbBizSeqNo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceLogisticsFreightflowTraderesultQueryModel(AlipayModel):
    biz_no: Optional[str] = None
    biz_scene: Optional[str] = None
    logistics_code: Optional[str] = None
    mode: Optional[str] = None
    mybank_app_id: Optional[str] = None
    operate_no: Optional[str] = None
    partner_id: Optional[str] = None
    spdb_parent_account_no: Optional[str] = None
    spdb_seq_no: Optional[FreigtFlowSpdbBizSeqNo] = None
    spdb_spec_params: Optional[FreightFlowSpdbSpecParams] = None
    spdb_tran_tp_dsc: Optional[str] = None
