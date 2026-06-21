#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.PayFlowTransDetailInfoModel import PayFlowTransDetailInfoModel
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class PayFlowShopInfoModel(AlipayModel):
    address: Optional[str] = None
    card_no: Optional[str] = None
    city: Optional[str] = None
    company_name: Optional[str] = None
    detail_list: Optional[List[PayFlowTransDetailInfoModel]] = None
    district: Optional[str] = None
    extend: Optional[str] = None
    first_date: Optional[str] = None
    industry_level_1: Optional[str] = None
    industry_level_2: Optional[str] = None
    industry_level_3: Optional[str] = None
    industry_level_4: Optional[str] = None
    last_date: Optional[str] = None
    ord_acnt_acv_12_m_suc: Optional[str] = None
    ord_acnt_acv_1_m_suc: Optional[str] = None
    ord_acnt_acv_3_m_suc: Optional[str] = None
    ord_acnt_acv_6_m_suc: Optional[str] = None
    ord_acnt_adf_12_m_suc: Optional[str] = None
    ord_acnt_adf_1_m_suc: Optional[str] = None
    ord_acnt_adf_3_m_suc: Optional[str] = None
    ord_acnt_adf_6_m_suc: Optional[str] = None
    ord_amt_acv_12_m_suc: Optional[str] = None
    ord_amt_acv_1_m_suc: Optional[str] = None
    ord_amt_acv_3_m_suc: Optional[str] = None
    ord_amt_acv_6_m_suc: Optional[str] = None
    ord_amt_adf_12_m_suc: Optional[str] = None
    ord_amt_adf_1_m_suc: Optional[str] = None
    ord_amt_adf_3_m_suc: Optional[str] = None
    ord_amt_adf_6_m_suc: Optional[str] = None
    platform_name: Optional[str] = None
    prevent_spam_flag: Optional[str] = None
    province: Optional[str] = None
    reg_no: Optional[str] = None
    shop_id: Optional[str] = None
    shop_name: Optional[str] = None
    sign_date: Optional[str] = None
    uscc: Optional[str] = None
