#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.OperationValueBaseDTO import OperationValueBaseDTO
from alipay.aop.api.domain.OperationValueLongDTO import OperationValueLongDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OpenApiOperationAnalysisTrafficPageAliasDTO(AlipayModel):
    alipay_app_id: Optional[str] = None
    alipay_app_name: Optional[str] = None
    channel_type: Optional[str] = None
    dt: Optional[str] = None
    end_page_user_cnt: Optional[OperationValueLongDTO] = None
    end_page_user_cnt_rate: Optional[OperationValueBaseDTO] = None
    guid_add_order_user_cvr: Optional[OperationValueBaseDTO] = None
    guid_add_user_cnt: Optional[OperationValueLongDTO] = None
    guid_order_user_cnt: Optional[OperationValueLongDTO] = None
    guid_share_cnt: Optional[OperationValueLongDTO] = None
    guid_share_user_cnt: Optional[OperationValueLongDTO] = None
    guid_visit_add_user_cvr: Optional[OperationValueBaseDTO] = None
    multi_app_id: Optional[str] = None
    multi_app_name: Optional[str] = None
    page_name: Optional[str] = None
    page_url: Optional[str] = None
    pv: Optional[OperationValueLongDTO] = None
    stay_second_avg: Optional[OperationValueLongDTO] = None
    uv: Optional[OperationValueLongDTO] = None
